using PromotedListings.DataAccess.DynamoDb;
using PromotedListings.DataAccess.DynamoDbEntities;

public class AdRepository : IAdRepository
{
    public async Task<IEnumerable<AdEntity>> GetAdsByListingIdAsync(IEnumerable<string> listingIds, CancellationToken cancellationToken)
    {
        var result = new ConcurrentBag<AdEntity>();
        var batchQuery = dynamoDBContext.BatchQuery();

        foreach (var id in listingIds)
        {
            var partitionKey = dynamoDBContext.KeyBuilder.Ad().SortKey(id);
            var sortKey = ((int)EntityType.Ad).ToString();


            batchQuery.Query(id,
                c => c.Query(partitionKey)
                 .SortKey(SortKeyCondition.Equal(sortKey))
                 .Index(ReverseAccessIndex.Create())
                 .Project<AdEntity>(),

                 (id, rows) =>
                 {
                     var ad = rows.EntityFactory.BuildEntity<AdEntity>();
                     if (ad != null)
                     {
                         result.Add(ad);
                     }
                 });
        }

        await batchQuery.ExecuteAsync(cancellationToken);
        return result;
    }
}